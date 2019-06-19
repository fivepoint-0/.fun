function numbersToRanges(numbers) {
    if (numbers.length == 2) {
        if (numbers[1] == numbers[0] + 1) {
            return [numbers]
        } else {
            return [
                [numbers[0], numbers[0]],
                [numbers[1], numbers[1]]
            ]
        }
    }
    let range = [numbers[0], numbers[0]];
    let ranges = [];

    for (let i = 1; i < numbers.length; i++) {
        if (numbers[i] == 1 + numbers[i - 1]) {
            range[1] = numbers[i];
            continue;
        }
        ranges.push(range);
        if (i == numbers.length - 1 && range[0] != range[1]) {
            ranges.push([numbers[i], numbers[i]])
            return ranges
        } else {
            ranges.push(range)
        }
        range = [numbers[i + 1], numbers[i + 1]];
    }

    ranges.push(range);
    return ranges;
}

console.log(
    numbersToRanges([1, 2, 3, 4, 5])
)