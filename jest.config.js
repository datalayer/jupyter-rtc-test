/*
 * The correctness suites of the TypeScript backends, one folder per layer.
 * They run in Node: no browser, no server. TypeScript is transpiled without
 * type-checking (the compiler does that); the ESM-only packages go through
 * Babel.
 */
const esModules = ['@jupyter/ydoc', '@jupyterlab', 'nanoid'].join('|');

module.exports = {
  testEnvironment: 'node',
  testRegex: '/src/__tests__/.*\\.spec\\.ts$',
  testPathIgnorePatterns: ['/node_modules/', '/lib/'],
  setupFiles: ['<rootDir>/src/__tests__/setup.ts'],
  transformIgnorePatterns: [`/node_modules/(?!(${esModules})/)`],
  transform: {
    '^.+\\.tsx?$': [
      'ts-jest',
      {
        tsconfig: {
          module: 'commonjs',
          esModuleInterop: true,
          target: 'ES2022',
          isolatedModules: true,
        },
      },
    ],
    '^.+\\.m?jsx?$': 'babel-jest',
  },
};
