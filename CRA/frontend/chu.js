
/*
 * Complete the 'find_year' function below.
 *
 * The function is expected to return an INTEGER array.
 * The function accepts following parameters:
 *  1. INTEGER n1
 *  2. INTEGER n2
 */
function find_year(n1, n2) {
    // Convert arguments to numbers (parseInt handles potential non-numeric input)
    n1 = parseInt(n1, 10);
    n2 = parseInt(n2, 10);

    // Check if both arguments are valid numbers
    if (isNaN(n1) || isNaN(n2)) {
        return []; // Return an empty array if either argument is not a number
    }

    const sundayYears = [];
    for (let year = n1; year <= n2; year++) {
        const date = new Date(year, 0, 1); // January 1st of the year
        if (date.getDay() === 0) { // Sunday is represented by 0
            sundayYears.push(year);
        }
    }
    return sundayYears;
}