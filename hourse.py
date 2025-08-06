import matplotlib as plt

class HorseTour:
    def __init__(self, board_size_x=8, board_size_y=8):
        self.board_size_x = board_size_x
        self.board_size_y = board_size_y
        self.board = [[-1 for _ in range(board_size_x)] for _ in range(board_size_y)]
        self.moves = [(-2, -1), (-1, -2), (1, -2), (2, -1),
                      (2, 1), (1, 2), (-1, 2), (-2, 1)]  # 马的8种走法
        self.path = []  # 存储走过的路径

    def is_valid_move(self, x, y):
        return (0 <= x < self.board_size_x and
                0 <= y < self.board_size_y and
                self.board[x][y] == -1)

    def next_warnsdorff(self, x, y):
        valid_move = 0
        for move_x, move_y in self.moves:
            nx, ny = x + move_x, y + move_y
            if self.is_valid_move(nx, ny):
                valid_move += 1
        return valid_move

    def visualize(self):
        plt.figure()


if __name__ == "__main__":
    tour = HorseTour()
    tour.visualize()