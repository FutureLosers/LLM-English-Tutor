def safe_print(*values, **options) -> None:
    """標準出力が利用できない起動環境でも処理を停止させずに出力する。"""
    try:
        print(*values, **options)
    except (OSError, ValueError):
        pass
