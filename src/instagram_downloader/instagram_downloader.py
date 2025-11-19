#!/usr/bin/env python3
"""
Instagram Downloader
인스타그램 게시물, 프로필, 해시태그 등을 다운로드하는 도구
"""

import argparse
import sys
import os
from pathlib import Path
import instaloader
from typing import Optional


class InstagramDownloader:
    """인스타그램 콘텐츠를 다운로드하는 클래스"""

    def __init__(self, download_dir: str = "downloads"):
        """
        InstagramDownloader 초기화

        Args:
            download_dir: 다운로드할 디렉토리 경로
        """
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(exist_ok=True)

        # Instaloader 인스턴스 생성
        self.loader = instaloader.Instaloader(
            dirname_pattern=str(self.download_dir / "{target}"),
            download_videos=True,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=True,
            compress_json=False,
            post_metadata_txt_pattern=""
        )

    def login(self, username: str, password: str) -> bool:
        """
        인스타그램에 로그인

        Args:
            username: 인스타그램 사용자명
            password: 비밀번호

        Returns:
            로그인 성공 여부
        """
        try:
            self.loader.login(username, password)
            print(f"✓ '{username}'으로 로그인 성공")
            return True
        except Exception as e:
            print(f"✗ 로그인 실패: {e}")
            return False

    def download_post(self, url: str) -> bool:
        """
        특정 게시물 다운로드

        Args:
            url: 인스타그램 게시물 URL (예: https://www.instagram.com/p/ABC123/)

        Returns:
            다운로드 성공 여부
        """
        try:
            # URL에서 shortcode 추출
            shortcode = url.split("/p/")[1].rstrip("/")

            # 게시물 가져오기
            post = instaloader.Post.from_shortcode(
                self.loader.context,
                shortcode
            )

            print(f"게시물 다운로드 중: {url}")
            self.loader.download_post(post, target="posts")
            print(f"✓ 다운로드 완료: {self.download_dir / 'posts'}")
            return True

        except Exception as e:
            print(f"✗ 게시물 다운로드 실패: {e}")
            return False

    def download_profile(
        self,
        username: str,
        max_posts: Optional[int] = None
    ) -> bool:
        """
        사용자 프로필의 게시물 다운로드

        Args:
            username: 인스타그램 사용자명
            max_posts: 다운로드할 최대 게시물 수 (None이면 전체)

        Returns:
            다운로드 성공 여부
        """
        try:
            print(f"프로필 다운로드 중: @{username}")

            # 프로필 가져오기
            profile = instaloader.Profile.from_username(
                self.loader.context,
                username
            )

            # 게시물 다운로드
            posts = profile.get_posts()

            count = 0
            for post in posts:
                if max_posts and count >= max_posts:
                    break

                try:
                    self.loader.download_post(post, target=username)
                    count += 1
                    print(f"  다운로드 완료: {count}/{max_posts if max_posts else '?'}")
                except Exception as e:
                    print(f"  게시물 건너뛰기: {e}")
                    continue

            print(f"✓ 총 {count}개 게시물 다운로드 완료: {self.download_dir / username}")
            return True

        except Exception as e:
            print(f"✗ 프로필 다운로드 실패: {e}")
            return False

    def download_hashtag(
        self,
        hashtag: str,
        max_posts: int = 50
    ) -> bool:
        """
        해시태그로 게시물 다운로드

        Args:
            hashtag: 해시태그 (# 없이)
            max_posts: 다운로드할 최대 게시물 수

        Returns:
            다운로드 성공 여부
        """
        try:
            print(f"해시태그 다운로드 중: #{hashtag}")

            # 해시태그 게시물 가져오기
            posts = instaloader.Hashtag.from_name(
                self.loader.context,
                hashtag
            ).get_posts()

            count = 0
            for post in posts:
                if count >= max_posts:
                    break

                try:
                    self.loader.download_post(
                        post,
                        target=f"hashtag_{hashtag}"
                    )
                    count += 1
                    print(f"  다운로드 완료: {count}/{max_posts}")
                except Exception as e:
                    print(f"  게시물 건너뛰기: {e}")
                    continue

            print(f"✓ 총 {count}개 게시물 다운로드 완료: {self.download_dir / f'hashtag_{hashtag}'}")
            return True

        except Exception as e:
            print(f"✗ 해시태그 다운로드 실패: {e}")
            return False


def main():
    """CLI 메인 함수"""
    parser = argparse.ArgumentParser(
        description="인스타그램 게시물, 프로필, 해시태그 다운로더",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
사용 예시:
  # 게시물 다운로드
  %(prog)s post https://www.instagram.com/p/ABC123/

  # 프로필 다운로드 (최대 10개)
  %(prog)s profile username -n 10

  # 해시태그 다운로드 (최대 20개)
  %(prog)s hashtag python -n 20

  # 로그인 후 다운로드 (비공개 계정용)
  %(prog)s profile username -u myusername -p mypassword
        """
    )

    parser.add_argument(
        "-d", "--download-dir",
        default="downloads",
        help="다운로드 디렉토리 (기본값: downloads)"
    )

    parser.add_argument(
        "-u", "--username",
        help="인스타그램 로그인 사용자명"
    )

    parser.add_argument(
        "-p", "--password",
        help="인스타그램 로그인 비밀번호"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        help="다운로드 모드",
        required=True
    )

    # 게시물 다운로드
    post_parser = subparsers.add_parser(
        "post",
        help="특정 게시물 다운로드"
    )
    post_parser.add_argument(
        "url",
        help="인스타그램 게시물 URL"
    )

    # 프로필 다운로드
    profile_parser = subparsers.add_parser(
        "profile",
        help="사용자 프로필 다운로드"
    )
    profile_parser.add_argument(
        "username",
        help="인스타그램 사용자명"
    )
    profile_parser.add_argument(
        "-n", "--max-posts",
        type=int,
        help="다운로드할 최대 게시물 수"
    )

    # 해시태그 다운로드
    hashtag_parser = subparsers.add_parser(
        "hashtag",
        help="해시태그로 게시물 다운로드"
    )
    hashtag_parser.add_argument(
        "hashtag",
        help="해시태그 (# 없이)"
    )
    hashtag_parser.add_argument(
        "-n", "--max-posts",
        type=int,
        default=50,
        help="다운로드할 최대 게시물 수 (기본값: 50)"
    )

    args = parser.parse_args()

    # 다운로더 초기화
    downloader = InstagramDownloader(args.download_dir)

    # 로그인 (선택사항)
    if args.username and args.password:
        if not downloader.login(args.username, args.password):
            print("로그인이 필요한 경우 --username과 --password를 모두 제공하세요.")
            return 1

    # 명령 실행
    success = False

    if args.command == "post":
        success = downloader.download_post(args.url)

    elif args.command == "profile":
        success = downloader.download_profile(
            args.username,
            args.max_posts
        )

    elif args.command == "hashtag":
        success = downloader.download_hashtag(
            args.hashtag,
            args.max_posts
        )

    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
