# solution.py

def pageCount(n: int, p: int) -> int:
    """
    Calculate the minimum number of pages to turn to reach page p
    in a book with n pages.

    You can start turning pages from the front or the back.
    Each page turn flips exactly one sheet (2 pages if possible).

    Args:
        n (int): Total number of pages in the book
        p (int): Target page number

    Returns:
        int: Minimum number of page turns required
    """
    if n <= 6:
        return min(p // 2, (n // 2) - (p // 2))

    if p == n or p == n - 1:
        return 0

    front = p // 2
    back = (n // 2) - (p // 2)
    return min(front, back)




def pageCountMultiple(n: int, targets: list[int]) -> list[int]:
    """
    Calculate the minimum number of pages to turn for multiple target pages
    in a book with n pages.

    Args:
        n (int): Total number of pages in the book
        targets (list[int]): List of target pages

    Returns:
        list[int]: List of minimum page turns for each target page
    """
    return [pageCount(n, p) for p in targets]