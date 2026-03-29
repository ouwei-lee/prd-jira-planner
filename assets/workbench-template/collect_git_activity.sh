#!/bin/sh

set -eu

mode="${1:-today}"
repo_path="${2:-$PWD}"

case "$mode" in
  today)
    git -C "$repo_path" log --since="today 00:00" --pretty=format:"%h|%ad|%s" --date=short
    ;;
  week)
    git -C "$repo_path" log --since="monday 00:00" --pretty=format:"%h|%ad|%s" --date=short
    ;;
  *)
    echo "Usage: ./collect_git_activity.sh [today|week] [repo-path]" >&2
    exit 1
    ;;
esac
