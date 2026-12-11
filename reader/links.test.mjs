import test from 'node:test'
import assert from 'node:assert/strict'
import { main, theories, resolveLink, validPath, readerUrl, sourceUrl, authorGuide } from './links.mjs'

const site = 'https://the-omega-institute.github.io/trureturing-source-theories/'
const input = { repo: theories, path: 'docs/develop/theory/ARITHMETIC_HOLOGRAPHIC_RT.md' }
const note = { repo: main, path: 'Library/QuantumBounds/codex2026finitertvariation.md' }
const files = new Set([input.path, note.path, 'README.md'])

test('cross-repository documents remain in the reader in both directions', () => {
  assert.equal(resolveLink('../../../' + note.path + '#result', input, site, files), readerUrl(site, note.path) + '#result')
  assert.equal(resolveLink('../../' + input.path + '#a', note, site, files), readerUrl(site, input.path) + '#a')
})
test('local fragments, images, escaped filenames, source code and external links', () => {
  assert.equal(resolveLink('#a', input, site, files), '#a')
  assert.equal(resolveLink('OTHER%20VOLUME.md#abc', input, site, files), readerUrl(site, 'docs/develop/theory/OTHER VOLUME.md') + '#abc')
  assert.equal(resolveLink('../../../README.md', input, site, files), readerUrl(site, 'README.md', theories))
  assert.equal(resolveLink('../../../D5/Some.lean#L3', input, site, files), sourceUrl(main,'D5/Some.lean') + '#L3')
  assert.equal(resolveLink('https://example.org/paper', note, site, files), 'https://example.org/paper')
  const media = 'docs/develop/theory/figure.png'
  assert.equal(resolveLink('figure.png', input, site, new Set([media]), true), sourceUrl(theories, media, true))
  assert.equal(validPath('../other.md'), false)
})

test('published CFMP supplements open the original program in the experiment repository', () => {
  const manuscript = { repo: theories, path: 'docs/develop/theory/CFMP_GEOMETRIC_REALIZATION_OBSERVATION_DYNAMICS.md' }
  const path = 'tools/scripts/agent/cfmp/cfmp_fibonacci_ramification_check.py'
  const url = 'https://github.com/the-omega-institute/trureturing-experiments/blob/8f34ab6e21dd646bbc2cebb801c094ae96a6fdf4/experiments/cfmp-fibonacci/author/cfmp_fibonacci_ramification_check.py'
  assert.equal(resolveLink('../../../' + path + '#L14', manuscript, site, files), url + '#L14')
  assert.equal(resolveLink(url, note, site, files), url)
})

test('finite-field and grid paper links open the original sources at their landed revision', () => {
  const prefix = 'https://github.com/the-omega-institute/trureturing-tools/blob/1e14271f6bbf7b7ed8136a36039f760a42dd73b8/tools/scripts/agent/'
  const archive = 'https://github.com/the-omega-institute/trureturing-experiments/blob/8f34ab6e21dd646bbc2cebb801c094ae96a6fdf4/experiments/'
  for (const [directory, name, project] of [
    ['rt/', 'verify_fig8_f9_exact_rt.py', 'figure-eight-f9'],
    ['rt/', 'verify_bouquet3_f13.py', 'figure-eight-f9'],
    ['rt/', 'verify_bouquet_k_msrd.py', 'figure-eight-f9'],
    ['grid-parity-transport/', 'verify_parity_transport.py', 'grid-parity-transport']
  ]) {
    const old = prefix + directory + name
    const expected = archive + project + '/author/' + name
    assert.equal(resolveLink(old + '?plain=1#L7', input, site, files), expected + '?plain=1#L7')
    assert.equal(resolveLink(old, input, site, files, true), old)
  }
  assert.equal(resolveLink(prefix + 'unrelated.py', input, site, files), prefix + 'unrelated.py')
})

test('the combinatorics manuscripts link to their own reproduction commands', () => {
  const base = 'https://github.com/the-omega-institute/trureturing-experiments/blob/e018a7fc8ff2c74d26b37b616991fe7a4c2e7257/experiments/'
  for (const [file, project] of [
    ['ERDOS_272_AP_INTERSECTION_ENDGAME', 'erdos272'],
    ['ERDOS_699_BINOMIAL_COMMON_PRIME', 'erdos699-lucas'],
    ['KNESER_TRIANGLE_RAMSEY', 'kneser-embeddings']
  ]) {
    const path = 'docs/develop/theory/' + file + '.md'
    assert.equal(authorGuide(path), base + project + '/author/README.md')
    assert.equal(authorGuide('Library/' + file + '.md'), undefined)
  }
  assert.equal(authorGuide(input.path), undefined)
})
