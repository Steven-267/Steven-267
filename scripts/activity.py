"""从 GitHub 公开数据生成主页统计图。运行前需登录 gh 或设置 GH_TOKEN。"""

import json
import subprocess
from pathlib import Path

USER = "Steven-267"
ASSET = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"


def search(extra="", page=1, size=1):
    query = f"is:pr is:public author:{USER} -user:{USER} {extra}".strip()
    result = json.loads(subprocess.check_output([
        "gh", "api", "--method", "GET", "search/issues",
        "-f", f"q={query}", "-F", f"per_page={size}", "-F", f"page={page}",
    ]))
    if result["incomplete_results"]:
        raise RuntimeError("GitHub 搜索未完成，保留原图")
    return result


def merged_stats():
    # 同一仓库可以有多个已合并的 PR，按仓库地址去重。
    rows = {}
    page = 1
    while True:
        result = search("is:merged", page, 100)
        rows.update((pr["id"], pr["repository_url"]) for pr in result["items"])
        if len(rows) == result["total_count"]:
            return len(rows), len(set(rows.values()))
        if len(result["items"]) < 100 or page >= 10:
            raise RuntimeError("合并记录不完整，保留原图")
        page += 1


def chart(total, merged, projects):
    if not 0 <= projects <= merged <= total:
        raise ValueError("统计不一致，保留原图")
    columns = []
    for x, value, label, color in (
        (150, merged, "Merged PRs", "#ffcd8e"),
        (450, projects, "Repos with merges", "#fff5df"),
        (750, total, "External PRs", "#fff5df"),
    ):
        columns.append(
            f'    <text x="{x}" y="77" font-size="62" font-weight="700" fill="{color}">{value:,}</text>\n'
            f'    <text x="{x}" y="121" font-size="28" fill="#c6dce3">{label}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="156" viewBox="0 0 900 156" role="img">
  <title>{merged} merged PRs across {projects} repositories, {total} external PRs in total.</title>
  <defs>
    <linearGradient id="sky" x2="1" y2="1">
      <stop stop-color="#10273c"/>
      <stop offset="1" stop-color="#17475a"/>
    </linearGradient>
  </defs>
  <rect width="900" height="156" fill="url(#sky)" rx="18"/>
  <path d="M300 32v92 M600 32v92" stroke="#426477" stroke-width="1.5"/>
  <g text-anchor="middle" font-family="Helvetica Neue, Helvetica, Arial, sans-serif">
{chr(10).join(columns)}
  </g>
</svg>
"""


def main():
    merged, projects = merged_stats()
    svg = chart(search()["total_count"], merged, projects)
    ASSET.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
