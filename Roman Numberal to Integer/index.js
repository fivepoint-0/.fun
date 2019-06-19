/**
 * @param {string} s
 * @return {number}
 */
var romanToInt = function (s) {
    map = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }
    var mult = 0;
    var total = 0;
    for (var i = s.length - 1; i >= 0; i--) {
        total += map[s[i]]
        if (map[s[i]] > map[s[i - 1]]) {
            total -= map[s[i - 1]]
            i--
        }
    }
    return total;
};