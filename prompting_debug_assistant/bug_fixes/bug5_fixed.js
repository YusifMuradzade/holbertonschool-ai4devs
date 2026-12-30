#!/usr/bin/node
function calculateTotal (price, tax) {
  const total = Number(price) + tax;

  return total;
}

const price = '100';
const tax = 20;

const result = calculateTotal(price, tax);

console.log(result);