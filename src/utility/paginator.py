class Paginator:
    """class Paginator"""

    def __init__(self, count: int, page: int) -> None:
        self.count = count
        self.page = page

    @property
    def offset(self) -> int:
        return self.count * (self.page - 1)


class PaginatorOrderBy(Paginator):
    """class Paginator with order"""

    def __init__(self, count: int, page: int, field: str, order: str) -> None:
        super().__init__(count, page)
        self.field = field
        self.order = order
