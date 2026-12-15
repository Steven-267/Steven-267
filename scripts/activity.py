"""从 GitHub 公开数据生成主页统计图。运行前需登录 gh 或设置 GH_TOKEN。"""

import json
import subprocess
from math import sqrt
from pathlib import Path

USER = "Steven-267"
ASSET = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"
CALENDAR = """
query Calendar($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount } }
      }
    }
  }
}
"""


def github(*args):
    return json.loads(subprocess.check_output(["gh", "api", *args]))


def count_prs(extra=""):
    query = f"is:pr is:public author:{USER} -user:{USER} {extra}".strip()
    result = github("--method", "GET", "search/issues", "-f", f"q={query}", "-F", "per_page=1")
    if result["incomplete_results"]:
        raise RuntimeError("GitHub 搜索未完成，保留原图")
    return result["total_count"]


def chart(total, merged, calendar):
    yearly = calendar["totalContributions"]
    weeks = [
        sum(day["contributionCount"] for day in week["contributionDays"])
        for week in calendar["weeks"]
    ]
    if not weeks or sum(weeks) != yearly or not 0 <= merged <= total:
        raise ValueError("统计不一致，保留原图")

    # 每根柱代表一周。平方根缩放让较少的活动也可见。
    maximum = max(1, max(weeks))
    bars = []
    for index, count in enumerate(weeks):
        x = 670 + index * 486 / len(weeks)
        height = round(77 * sqrt(count / maximum)) + 5
        fill = "#2b495b" if not count else "url(#dawn)"
        bars.append(
            f'    <rect x="{x:.1f}" y="{120-height}" width="6" height="{height}" '
            f'rx="3" fill="{fill}"/>'
        )
    columns = []
    for x, value, label in (
        (46, total, "External PRs"),
        (254, merged, "Merged"),
        (428, yearly, "Contributions · 1y"),
    ):
        columns.append(
            f'    <text x="{x}" y="79" font-size="54" font-weight="700">{value:,}</text>\n'
            f'    <text x="{x}" y="119" font-size="24" fill="#bdd4dd">{label}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="164" viewBox="0 0 1200 164" role="img">
  <title>{total} public pull requests to other accounts, {merged} merged. {yearly} contributions in the past year.</title>
  <defs>
    <linearGradient id="dawn" x2="0" y2="1">
      <stop stop-color="#ffdb97"/>
      <stop offset="1" stop-color="#f28a65"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="164" fill="#0b2337" rx="22"/>
  <path d="M216 40v84 M390 40v84" stroke="#315265" stroke-width="2"/>
  <g fill="#fff5df" font-family="Helvetica Neue, Helvetica, Arial, sans-serif">
{chr(10).join(columns)}
  </g>
  <g>
{chr(10).join(bars)}
  </g>
</svg>
"""


def main():
    data = github("graphql", "-f", f"query={CALENDAR}", "-f", f"login={USER}")
    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    svg = chart(count_prs(), count_prs("is:merged"), calendar)
    ASSET.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
