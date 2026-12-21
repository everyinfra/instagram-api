# Instagram API

[English](#english) · [中文](#中文)

## English

This repo reads public Instagram data with Python or curl. You can look up a public account's profile and posts, read a post's comments, and find posts by hashtag. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $0.56 to $0.79 per 1,000 calls, billed pay-as-you-go in USD with per-key spend caps and RPM limits. All 39 capabilities: <https://everyinfra.com/en/instagram-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_intro>

Also in this repo:

| Platform | What the example reads | Per 1,000 calls | All endpoints |
|---|---|---|---|
| [Facebook](facebook/) | Read a public page's profile and posts, and read a single post and its comments | $0.56 to $2.78 | [20](https://everyinfra.com/en/facebook-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=facebook_en_table) |
| [Threads](threads/) | Search posts by keyword, read a single post and its replies, and look up an account's profile and posts | $0.56 to $0.78 | [25](https://everyinfra.com/en/threads-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=threads_en_table) |

### Quick start

```bash
git clone https://github.com/everyinfra/instagram-api.git
cd instagram-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py user natgeo
python main.py posts natgeo --out posts.csv
python main.py comments "<post url>" --out comments.csv
python main.py hashtag coffee --out hashtag.csv
```

- For `user` and `posts`, pass a username without @, for example natgeo.
- For `comments`, pass the `url` from a `posts` result, for example https://www.instagram.com/p/<shortcode>/. A private or deleted post returns an empty result and is not charged.
- For `hashtag`, pass the tag without #.
- `posts` is slow, so the API first answers HTTP 202 with a `poll_url`. `main.py` polls it until the result is ready. With curl, GET `https://api.everyinfra.com` + `poll_url` to read the result. Polling is not charged.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"instagram","action":"profile","params":{"username":"natgeo"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `user_posts`, `comments`, and `hashtag` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `profile` | $0.56 |
| `user_posts` | $0.56 |
| `comments` | $0.79 |
| `hashtag` | $0.56 |

- Billing is per call, about $0.00056 to $0.00079 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Each page fetched with `--pages` counts as one call.
- Prices for the other 34 Instagram capabilities are on the platform page: <https://everyinfra.com/en/instagram-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_pricing>

### All endpoints and prices

39 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Post details | `post` | $0.56 |
| Details | `profile` | $0.56 |
| Account insights | `persona` | $0.56 |
| Posts by user | `user_posts` | $0.56 |
| Content discovery | `discover` | $0.56 |
| Comments | `comments` | $0.79 |
| Reels | `reels` | $1.19 |
| Hashtag | `hashtag` | $0.56 |
| Followers | `followers` | $0.56 |
| Follower list | `followers_list` | $0.56 |
| Following list | `following_list` | $0.56 |
| Account search | `user_search` | $4.81 |
| Reels search | `reels_search` | $7.19 |
| Similar accounts | `similar_profiles` | $8.81 |
| Tagged posts | `tagged_posts` | $7.44 |
| Stories | `stories` | $1.50 |
| Story highlights | `highlights` | $1.60 |
| Comment replies | `comment_replies` | $0.88 |
| Post likers | `likers` | $1.32 |
| Posts at a location | `location_posts` | $0.56 |
| Reels using a music track | `audio_posts` | $0.56 |
| Explore | `explore` | $0.56 |
| Engagement statistics | `engagement` | $0.56 |
| Profile by numeric ID | `profile_by_id` | $0.56 |
| About this account | `user_about` | $0.56 |
| Location details | `location_info` | $0.56 |
| Link recognition | `resolve_links` | $0.56 |
| Post embed code | `oembed` | $0.56 |
| Post caption translation | `post_translation` | $6.39 |
| Nearby locations | `location_nearby` | $0.56 |
| Coordinate locations | `coordinate_locations` | $1.88 |
| Hashtag search | `hashtag_search` | $0.56 |
| Stories in a highlight | `highlight_stories` | $0.56 |
| Comment translations | `comment_translations` | $6.39 |
| Recommended Reels | `recommended_reels` | $1.18 |
| User reposts | `user_reposts` | $0.56 |
| Cities in a country | `location_cities` | $0.56 |
| Locations in a city | `city_locations` | $0.56 |
| Profiles in bulk | `profiles_batch` | $0.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/instagram-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `following_count` | Accounts followed. null means not disclosed, not 0. |
| `post_count` | Total posts. null means not disclosed, not 0. |
| `is_private` | Whether the account is private. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `is_business` | Whether the account is a business account. |
| `is_professional` | Whether the account is a professional account (business or creator). |
| `external_url` | External link on the profile. |
| `avatar_url` | Avatar image link. |
| `user_id` | User's unique ID on the platform. |
| `avatar_hd_url` | High-resolution avatar URL (avatar_url is the small image). |
| `external_urls` | All external links in the bio: url, title (external_url is only the first one). |
| `has_reels` | Whether the account has posted Reels. |
| `highlight_count` | Number of Highlights. |
| `recent_posts` | Latest posts on the profile page (pinned posts included), as an array; each entry is one post with the same fields as a row of user_posts (a field appears only when it has a value). |
| `url` | Link to the record on the platform. |
| `reels_count` | Number of Reels the account has posted (integer). |
| `threads_username` | Name shown on the Threads badge on the profile; usually the person's Threads username. |
| `fbid` | Another numeric ID that Meta assigns to the account; it is not the same number as user_id. |
| `account_type` | Account type: personal (individual), business or creator. |
| `bio_links_detail` | Each link in the bio section, one entry per link: url (the real address, with the redirect layer Instagram wraps around it removed), title (link title, present only on some links), type (link type given by Instagram, such as external). external_urls holds the url and title of the same links. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/instagram-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `post_id` | Post shortcode: the part of the link after /p/ or /reel/ (not a numeric ID). |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `media_type` | Only two values: video (videos; Reels are also video) and image (images; carousel posts are also recorded as image, and when product_type is present, a product_type of carousel_container marks a carousel). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `id` | The record's unique ID on the platform. |
| `image_url` | Image link. |
| `author_id` | Author's unique ID on the platform. |
| `width` | Width of the original image or video, in pixels. |
| `height` | Height of the original image or video, in pixels. |
| `video_url` | Video file URL: the complete mp4 with sound, playable directly. |

All parameters and fields: <https://everyinfra.com/en/instagram-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_fields_user_posts>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `post_url` | Post link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/instagram-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_fields_comments>

#### `hashtag` (topic content)

| Field | Meaning |
|---|---|
| `post_id` | Post shortcode: the part of the link after /p/ or /reel/ (not a numeric ID). |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `media_type` | Only two values: video (videos; Reels are also video) and image (images; carousel posts are also recorded as image, and when product_type is present, a product_type of carousel_container marks a carousel). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_name` | Author's display name. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `id` | The record's unique ID on the platform. |
| `image_url` | Image link. |
| `author_id` | Author's unique ID on the platform. |
| `width` | Width of the original image or video, in pixels. |
| `height` | Height of the original image or video, in pixels. |
| `hashtags` | Hashtags in the text, in order of appearance; absent when there are none. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `location` | Location description passed through as is; the format varies by platform. |
| `video_url` | Video file URL: the complete mp4 with sound, playable directly. |

All parameters and fields: <https://everyinfra.com/en/instagram-api/hashtag?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_fields_hashtag>

### FAQ

**Do I need an Instagram account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $0.56 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. When `urls` holds several links, each link counts as one call. Trial credit can be claimed in the console. Prices: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_faq>

**Can I connect the Instagram API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=en_faq>.

**What legal points apply when I use Instagram data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py user natgeo` | 2026-11-25 13:13 | 1 | $0.000556 |
| `python main.py posts natgeo --out posts.csv` | 2026-11-25 13:13 | 30 | $0.000556 |
| `python main.py comments "<post url>" --out comments.csv` | 2026-11-25 13:14 | 10 | $0.000792 |
| `python main.py hashtag coffee --out hashtag.csv` | 2026-11-25 13:15 | 30 | $0.000556 |

## 中文

本仓库用 Python 或 curl 读 Instagram 公开数据：查公开账号资料和账号帖子，读帖子评论，按话题标签找帖子。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $0.56 到 $0.79，按调用次数美元计费，支持单 Key 消费上限与速率限制。全部 39 个接口：<https://everyinfra.com/instagram-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_intro>

这个仓里还有：

| 平台 | 示例里有什么 | 每千次 | 全部接口 |
|---|---|---|---|
| [Facebook](facebook/) | 读公开主页资料和主页帖子，读单条帖子和帖子评论 | $0.56 到 $2.78 | [20](https://everyinfra.com/facebook-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=facebook_zh_table) |
| [Threads](threads/) | 按关键词搜帖子，读单条帖子和回复，查账号资料和他发布的帖子 | $0.56 到 $0.78 | [25](https://everyinfra.com/threads-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=threads_zh_table) |

### 快速开始

```bash
git clone https://github.com/everyinfra/instagram-api.git
cd instagram-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py user natgeo
python main.py posts natgeo --out posts.csv
python main.py comments "<帖子链接>" --out comments.csv
python main.py hashtag coffee --out hashtag.csv
```

- `user` 和 `posts` 传账号名（不带 @），如 natgeo。
- `comments` 传 `posts` 结果里的 `url`，形如 https://www.instagram.com/p/<短码>/；私密或已删除的帖子返回空结果，不扣费。
- `hashtag` 传不带 # 的标签。
- `posts` 比较慢，接口先回 HTTP 202 和 `poll_url`，`main.py` 会自己轮询到出结果；用 curl 时再 GET 一次 `https://api.everyinfra.com` + `poll_url` 取结果，轮询不另收费。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"instagram","action":"profile","params":{"username":"natgeo"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`user_posts`、`comments`、`hashtag` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 主页或对象详情 | `profile` | $0.56 |
| 用户内容 | `user_posts` | $0.56 |
| 评论 | `comments` | $0.79 |
| 话题内容 | `hashtag` | $0.56 |

- 按调用次数计费，每次约 $0.00056 到 $0.00079，无月费，可在控制台设置单 Key 消费上限与 RPM 速率限制。
- `--pages` 翻的每一页算一次调用。

### 全部接口和价格

这个平台线上共 39 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 单条内容 | `post` | $0.56 |
| 主页或对象详情 | `profile` | $0.56 |
| 账号画像 | `persona` | $0.56 |
| 用户内容 | `user_posts` | $0.56 |
| 内容发现 | `discover` | $0.56 |
| 评论 | `comments` | $0.79 |
| Reels 短视频 | `reels` | $1.19 |
| 话题内容 | `hashtag` | $0.56 |
| 粉丝数量 | `followers` | $0.56 |
| 粉丝列表 | `followers_list` | $0.56 |
| 关注列表 | `following_list` | $0.56 |
| 账号搜索 | `user_search` | $4.81 |
| Reels 关键词搜索 | `reels_search` | $7.19 |
| 相似账号 | `similar_profiles` | $8.81 |
| 被标记的帖子 | `tagged_posts` | $7.44 |
| Stories 内容 | `stories` | $1.50 |
| 精选合集 | `highlights` | $1.60 |
| 评论回复 | `comment_replies` | $0.88 |
| 点赞用户列表 | `likers` | $1.32 |
| 地点下的帖子 | `location_posts` | $0.56 |
| 同一段音乐的 Reels | `audio_posts` | $0.56 |
| 发现页推荐 | `explore` | $0.56 |
| 互动率统计 | `engagement` | $0.56 |
| 按编号查账号 | `profile_by_id` | $0.56 |
| 账号所在地与改名记录 | `user_about` | $0.56 |
| 地点资料 | `location_info` | $0.56 |
| 链接识别 | `resolve_links` | $0.56 |
| 帖子嵌入代码 | `oembed` | $0.56 |
| 帖子正文翻译 | `post_translation` | $6.39 |
| 附近的地点 | `location_nearby` | $0.56 |
| 按坐标找地点 | `coordinate_locations` | $1.88 |
| 话题搜索 | `hashtag_search` | $0.56 |
| 精选合集里的快拍 | `highlight_stories` | $0.56 |
| 评论翻译 | `comment_translations` | $6.39 |
| 推荐 Reels | `recommended_reels` | $1.18 |
| 账号转发的帖子 | `user_reposts` | $0.56 |
| 国家下的城市 | `location_cities` | $0.56 |
| 城市下的地点 | `city_locations` | $0.56 |
| 批量查账号 | `profiles_batch` | $0.56 |

每个接口的参数和返回字段：<https://everyinfra.com/instagram-api?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `follower_count` | 粉丝数。 |
| `following_count` | 关注数。 |
| `post_count` | 发布内容总数。 |
| `is_private` | 是否私密账号。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `is_business` | 是否为商家账号。 |
| `is_professional` | 是否为专业账号（商家或创作者）。 |
| `external_url` | 主页外链。 |
| `avatar_url` | 头像图片链接。 |
| `user_id` | 用户在原平台的唯一 ID。 |
| `avatar_hd_url` | 高清头像链接（avatar_url 是小图）。 |
| `external_urls` | 简介里的全部外链：url、title（external_url 只是第一个）。 |
| `has_reels` | 是否发过 Reels。 |
| `highlight_count` | 精选快拍（Highlights）个数。 |
| `recent_posts` | 主页上最新的几条帖子（含置顶帖），数组，每项是一条帖子，字段和 user_posts 的一行相同（有值才出现）。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `reels_count` | 这个账号发过的 Reels 条数（整数）。 |
| `threads_username` | 主页上 Threads 徽章显示的名字，一般就是这个人的 Threads 用户名。 |
| `fbid` | Meta 给这个账号的另一个数字编号，和 user_id 不是同一个数。 |
| `account_type` | 账号类型：personal 个人、business 商家、creator 创作者。 |
| `bio_links_detail` | 简介区的每个链接，一个链接一项：url（真实地址，已去掉 Instagram 包的那层跳转）、title（链接标题，有的才带）、type（Instagram 给的链接类型，如 external）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/instagram-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `post_id` | 帖子短码，就是链接里 /p/ 或 /reel/ 后面那段（不是数字编号）。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `media_type` | 取值只有两个：video（视频，Reels 也是 video）、image（图片；轮播帖也记作 image，有 product_type 时，product_type 为 carousel_container 的就是轮播）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `id` | 该记录在原平台上的唯一标识。 |
| `image_url` | 图片链接。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `width` | 原图或原视频的宽，像素。 |
| `height` | 原图或原视频的高，像素。 |
| `video_url` | 视频文件链接：带声音的完整 mp4，能直接播放。 |

完整参数和字段：<https://everyinfra.com/instagram-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_fields_user_posts>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `post_url` | 帖子链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/instagram-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_fields_comments>

#### `hashtag`（话题内容）

| 字段 | 含义 |
|---|---|
| `post_id` | 帖子短码，就是链接里 /p/ 或 /reel/ 后面那段（不是数字编号）。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `media_type` | 取值只有两个：video（视频，Reels 也是 video）、image（图片；轮播帖也记作 image，有 product_type 时，product_type 为 carousel_container 的就是轮播）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_name` | 作者昵称（显示名）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `id` | 该记录在原平台上的唯一标识。 |
| `image_url` | 图片链接。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `width` | 原图或原视频的宽，像素。 |
| `height` | 原图或原视频的高，像素。 |
| `hashtags` | 正文里的话题标签数组，按出现顺序；没有时不出现这个字段。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `location` | 地理位置描述，原文透传，格式随平台而异。 |
| `video_url` | 视频文件链接：带声音的完整 mp4，能直接播放。 |

完整参数和字段：<https://everyinfra.com/instagram-api/hashtag?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_fields_hashtag>

### 常见问题

**调用时要不要提供 Instagram 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $0.56 起，无月费，支持单 Key 消费上限与速率限制；`urls` 传多个链接时每个算一次。试用额度要在控制台领取。价格见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_faq>

**能把 Instagram 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=instagram-api&utm_content=zh_faq>。

**用 Instagram 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py user natgeo` | 2026-11-25 13:13 | 1 | $0.000556 |
| `python main.py posts natgeo --out posts.csv` | 2026-11-25 13:13 | 30 | $0.000556 |
| `python main.py comments "<帖子链接>" --out comments.csv` | 2026-11-25 13:14 | 10 | $0.000792 |
| `python main.py hashtag coffee --out hashtag.csv` | 2026-11-25 13:15 | 30 | $0.000556 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "follower_count": 267422686,
  "following_count": 195,
  "post_count": 32209,
  "highlight_count": 1,
  "reels_count": 1
}
```

<!-- ecosystem-shelf -->
## Official EveryInfra Ecosystem (138 Platforms · 1,142 Structured APIs)

- **Cloud CLI** (no local Chrome/cookies): [`everyinfra/everyinfra-cli`](https://github.com/everyinfra/everyinfra-cli) (`npx @everyinfra/cli` · `uvx --from everyinfra-cli everyinfra`)
- **Dify Marketplace Official Plugin**: [EveryInfra on Dify Marketplace](https://marketplace.dify.ai/plugins/everyinfra/everyinfra)
- **n8n Verified Community Node**: [`n8n-nodes-everyinfra@0.2.3`](https://github.com/everyinfra/n8n-nodes-everyinfra)
- **Official Chrome Extension**: [EveryInfra on Chrome Web Store](https://chromewebstore.google.com/detail/gnmkblkcbedikacekhcbjklafgdifknk)
- **MCP Server & SDKs** (Node · Python · Go · Ruby · LangChain · CrewAI · LlamaIndex · Haystack · PydanticAI · OpenAI Agents · Vercel AI): [`everyinfra/everyinfra-agent-plugins`](https://github.com/everyinfra/everyinfra-agent-plugins)
- **Full API Docs & Console**: [everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=d1-repo-ig-b1)
<!-- /ecosystem-shelf -->

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com/en/instagram-api?ref=d1-repo-ig-b1)
<!-- /company-info -->

## License

MIT
