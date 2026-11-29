# Reddit HTML Article Publisher
Proposed local Python utility for converting original HTML articles to Markdown and submitting individually reviewed posts, including disclosed promotional links only where permitted. No bulk posting or filter bypass.

Install: `pip install -r requirements.txt`

Place your article in `index.html`, then run `python reddit_publisher.py` to preview and generate `article.md` without API access.

Publishing requires Reddit approval and authorized OAuth credentials with submit scope. Configure REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_REFRESH_TOKEN and REDDIT_USER_AGENT as local environment variables. Never commit credentials. Run `python reddit_publisher.py --publish` only after approval and checking subreddit rules. Confirm each submission manually. No automatic retries.

API approval, pricing, moderation and indexing are not guaranteed. Devvit suitability has not been verified. This prototype has not been tested against the live Reddit API.
