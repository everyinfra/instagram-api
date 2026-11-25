"""Instagram API 示例（Instagram API in Python）。

  python main.py user natgeo                              # 账号资料 / account profile
  python main.py posts natgeo --out posts.csv             # 账号的帖子 / an account's posts
  python main.py comments "<帖子链接>" --out comments.csv # 帖子评论 / comments
  python main.py hashtag coffee --out hashtag.csv         # 话题帖子 / hashtag posts
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    u = sub.add_parser("user", help="账号资料 / account profile")
    u.add_argument("username")
    po = sub.add_parser("posts", help="账号的帖子 / an account's posts")
    po.add_argument("username")
    c = sub.add_parser("comments", help="帖子评论 / comments of one post")
    c.add_argument("url")
    h = sub.add_parser("hashtag", help="话题标签下的帖子 / posts under a hashtag")
    h.add_argument("hashtag")
    for x in (po, c):
        x.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (u, po, c, h):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "user":
        rows, charged = fetch("profile", {"username": a.username})
    elif a.cmd == "posts":
        rows, charged = fetch("user_posts", {"username": a.username}, a.pages)
    elif a.cmd == "comments":
        rows, charged = fetch("comments", {"url": a.url}, a.pages)
    else:
        rows, charged = fetch("hashtag", {"hashtag": a.hashtag})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
