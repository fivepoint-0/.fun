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


var assert = require("assert");

// Full Range
describe("numbersToRanges", function () {
    describe("[1, 2, 3, 4, 5]", function () {
        it("Full Range | should return [[1, 5]]", function () {
            assert.deepEqual(numbersToRanges([1, 2, 3, 4, 5]), [
                [1, 5]
            ]);
        });
    });
});

// Short List
describe("numbersToRanges", function () {
    describe('[1, 5]', function () {
        it("Short List | should return [[1, 1], [5, 5]]", function () {
            assert.deepEqual(numbersToRanges([1, 5]), [
                [1, 1],
                [5, 5]
            ]);
        });
    })
});

// failed example
describe("numbersToRanges", function () {
    describe('[1, 2, 3, 5]', function () {
        it("Last item singled out | should return [[1, 3], [5, 5]]", function () {
            assert.deepEqual(numbersToRanges([1, 2, 3, 5]), [
                [1, 3],
                [5, 5]
            ]);
        });
    })
});