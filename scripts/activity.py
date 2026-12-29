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
        x = 488 + index * 674 / len(weeks)
        height = round(66 * sqrt(count / maximum)) + 4
        fill = "#2b495b" if not count else "url(#dawn)"
        bars.append(
            f'    <rect x="{x:.1f}" y="{133-height}" width="8" height="{height}" '
            f'rx="4" fill="{fill}"/>'
        )
    columns = []
    for x, value, label in (
        (46, total, "External PRs"),
        (282, merged, "Merged"),
    ):
        columns.append(
            f'    <text x="{x}" y="90" font-size="64" font-weight="700">{value:,}</text>\n'
            f'    <text x="{x}" y="132" font-size="27" fill="#bdd4dd">{label}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="176" viewBox="0 0 1200 176" role="img">
  <title>{total} public pull requests to other accounts, {merged} merged. Weekly contributions over the past year.</title>
  <defs>
    <linearGradient id="dawn" x2="0" y2="1">
      <stop stop-color="#ffdb97"/>
      <stop offset="1" stop-color="#f28a65"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="176" fill="#0b2337" rx="22"/>
  <path d="M238 38v100 M438 38v100" stroke="#315265" stroke-width="2"/>
  <g fill="#fff5df" font-family="Helvetica Neue, Helvetica, Arial, sans-serif">
{chr(10).join(columns)}
    <text x="488" y="47" font-size="26" fill="#bdd4dd">Weekly contributions</text>
    <text x="1156" y="47" font-size="24" text-anchor="end" fill="#bdd4dd">Past year</text>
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
