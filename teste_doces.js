// Confere a regra do tabuleiro: node teste_doces.js
const assert = require('assert'), R = require('./doces.js');
for (let n = 0; n < 500; n++) {
  const g = R.sorteia();
  assert.equal(R.trios(g).size, 0, 'começa sem trio pronto');
  const [a, b] = R.jogada(g); assert(R.vizinhos(a, b));
  [g[a], g[b]] = [g[b], g[a]]; assert(R.trios(g).size >= 3, 'a jogada sugerida junta três');
}
assert(!R.vizinhos(6, 7), 'fim de uma linha não encosta no começo da outra');
assert.equal(R.jogada(Array.from({ length: 49 }, (_, i) => (i % 7 + 2 * Math.floor(i / 7)) % 5)), null, 'percebe tabuleiro sem jogada');
console.log('regra dos doces: certo');
