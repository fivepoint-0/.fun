/** @Numbers */
/**
 * Turn single phone numbers into ranges
 * @param {string[]|number[]} numbers
 numbers
 * @returns {number[][]} ranges
 */
const numbersToRanges = function(numbers) {
  // Remove duplicates and sort
  numbers = Array.from(new Set(numbers.map(number => parseInt(number)))).sort(
    (a, b) => {
      return a - b;
    }
  );
  if (numbers.length == 1 || numbers.length == 2) {
    return [[numbers[0], numbers[numbers.length - 1]]];
  }
  let range = [numbers[0], numbers[1]];
  let returnVal = [];
  for (let i = 2; i < numbers.length; i++) {
    if (numbers[i] == range[1] + 1) {
      range[1] = numbers[i];
    } else {
      if (range[1] == numbers[i]) {
        continue;
      }
      returnVal.push(range);
      if (i == numbers.length - 1) {
        range = [numbers[i], numbers[i]];
        returnVal.push(range);
        return returnVal;
      } else {
        range = [numbers[i], numbers[i]];
      }
    }
  }
  returnVal.push(range);
  return returnVal;
};

module.exports = {
  numbersToRanges: numbersToRanges
};
