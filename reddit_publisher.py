import os
import argparse
from pathlib import Path
from markdownify import markdownify
from bs4 import BeautifulSoup


def main():
    parser = argparse.ArgumentParser(description='Convert HTML to Markdown and optionally submit an approved Reddit post.')
    parser.add_argument('--publish', action='store_true')
    parser.add_argument('--file', default='index.html')
    args = parser.parse_args()
    soup = BeautifulSoup(Path(args.file).read_text(encoding='utf-8'), 'html.parser')
    for tag in soup(['script', 'style', 'noscript']):
        tag.decompose()
    heading = soup.find('h1')
    title = heading.get_text(' ', strip=True) if heading else input('Post title: ').strip()
    if heading:
        heading.decompose()
    body = markdownify(str(soup.body or soup), heading_style='ATX').strip()
    Path('article.md').write_text(body, encoding='utf-8')
    print(f'Title: {title}\n\n{body}')
    if not args.publish:
        print('\nPreview saved to article.md. No post submitted.')
        return
    import praw
    subreddit = input('Subreddit name (without r/): ').strip()
    if input('Confirm API approval, subreddit permission and submission (type YES): ') != 'YES':
        return
    reddit = praw.Reddit(client_id=os.environ['REDDIT_CLIENT_ID'], client_secret=os.environ['REDDIT_CLIENT_SECRET'], refresh_token=os.environ['REDDIT_REFRESH_TOKEN'], user_agent=os.environ['REDDIT_USER_AGENT'])
    post = reddit.subreddit(subreddit).submit(title=title, selftext=body)
    print('Submitted: https://www.reddit.com' + post.permalink)
    print('Submission does not guarantee moderation approval or indexing.')

if __name__ == '__main__':
    main()
