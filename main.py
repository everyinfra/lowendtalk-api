"""LowEndTalk API 示例（LowEndTalk API in Python）。

  python main.py latest --out latest.csv                  # 最新讨论 / latest
  python main.py category offers --out offers.csv         # 分类讨论 / category
  python main.py thread "<讨论链接>" --out thread.json    # 讨论正文 / discussion
  python main.py comments "<讨论链接>" --out comments.csv # 评论 / comments
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("latest", help="最新讨论 / latest discussions")
    c = sub.add_parser("category", help="分类下的讨论 / a category")
    c.add_argument("category")
    t = sub.add_parser("thread", help="讨论正文 / one discussion")
    t.add_argument("url")
    co = sub.add_parser("comments", help="讨论的评论 / comments")
    co.add_argument("url")
    co.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (l, c, t, co):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "latest":
        rows, charged = fetch("latest_posts", {})
    elif a.cmd == "category":
        rows, charged = fetch("category_posts", {"category": a.category})
    elif a.cmd == "thread":
        rows, charged = fetch("post_detail", {"url": a.url})
    else:
        rows, charged = fetch("comments", {"url": a.url}, a.pages)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
