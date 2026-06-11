// FizzBuzz: 1〜20 を出力
// - 3 の倍数 → "Fizz"
// - 5 の倍数 → "Buzz"
// - 15 の倍数 → "FizzBuzz"
// - それ以外 → 数字

function fizzbuzz(n) {
  if (n % 15 === 0) return "FizzBuzz";
  if (n % 3 === 0) return "Fizz";
  if (n % 5 === 0) return "Buzz";
  return String(n);
}

for (let i = 1; i <= 20; i++) {
  console.log(fizzbuzz(i));
}
