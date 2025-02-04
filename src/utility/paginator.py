

class Paginator:
    """class Paginator"""
    
    def __init__(self, count: int, page: int) -> None:
        self.count = count
        self.page = page
        
    @property
    def offset(self) -> int:
        return self.count * (self.page - 1)
        