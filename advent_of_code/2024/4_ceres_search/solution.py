from itertools import product


def search_word_at(word: str, grid: list[str], i: int, j: int) -> int:
    if word[0] != grid[i][j]:
        return 0
    count, len_word, rows, cols = 0, len(word), len(grid), len(grid[0])

    count += sum(0 <= j + dj < cols and grid[i][j + dj] == word[dj]
                 for dj in range(len_word)) == len_word
    count += sum(0 <= i + dx < rows and 0 <= j + dx < cols and grid[i + dx][j + dx] == word[dx]
                 for dx in range(len_word)) == len_word
    count += sum(0 <= i + di < cols and grid[i + di][j] == word[di]
                 for di in range(len_word)) == len_word
    count += sum(0 <= i + dx < rows and 0 <= j - dx < cols and grid[i + dx][j - dx] == word[dx]
                 for dx in range(len_word)) == len_word
    count += sum(0 <= j - dj < cols and grid[i][j - dj] == word[dj]
                 for dj in range(len_word)) == len_word
    count += sum(0 <= i - dx < rows and 0 <= j - dx < cols and grid[i - dx][j - dx] == word[dx]
                 for dx in range(len_word)) == len_word
    count += sum(0 <= i - di < cols and grid[i - di][j] == word[di]
                 for di in range(len_word)) == len_word
    count += sum(0 <= i - dx < rows and 0 <= j + dx < cols and grid[i - dx][j + dx] == word[dx]
                 for dx in range(len_word)) == len_word

    return count


def search_word(word: str, grid: list[str]) -> int:
    return sum(search_word_at(word, grid, i, j) for i, j in product(range(len(grid)), range(len(grid[0]))))


def search_x_shape(word: str, grid: list[str]) -> int:
    return sum(search_x_shape_at(word, grid, i, j) for i, j in product(range(len(grid)), range(len(grid[0]))))


def search_x_shape_at(word: str, grid: list[str], i: int, j: int) -> bool:
    len_word = len(word)
    mid, rows, cols = len_word // 2, len(grid), len(grid[0])

    if grid[i][j] != word[mid]:
        return False

    one_arm = "".join(grid[i + dx][j + dx] if 0 <= i + dx < rows and 0 <= j + dx < cols else ""
                      for dx in range(-mid, mid + 1))
    another_arm = "".join(grid[i + dx][j - dx] if 0 <= i + dx < rows and 0 <= j - dx < cols else ""
                          for dx in range(-mid, mid + 1))

    return (one_arm == word or one_arm[::-1] == word) and (another_arm == word or another_arm[::-1] == word)


def main():
    with open('input.txt') as input_file:
        lines = list(map(str.strip, input_file.readlines()))
    print(f'Part 1: {search_word("XMAS", lines)}')
    print(f'Part 2: {search_x_shape("MAS", lines)}')


if __name__ == "__main__":
    main()
