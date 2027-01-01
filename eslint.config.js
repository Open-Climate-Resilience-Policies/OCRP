const js = require('@eslint/js');
const globals = require('globals');

module.exports = [
  js.configs.recommended,
  {
    files: ['assets/js/**/*.js'],
    languageOptions: {
      ecmaVersion: 2022,
      sourceType: 'script',
      globals: { ...globals.browser },
    },
    rules: {
      'no-console': 'off',
      'no-unused-vars': ['warn', { caughtErrors: 'none' }],
    },
  },
  {
    files: ['assets/js/accessibility-test.js', 'tests/behavior/**/*.js'],
    languageOptions: {
      ecmaVersion: 2022,
      sourceType: 'commonjs',
      globals: { ...globals.node, ...globals.browser },
    },
    rules: {
      'no-console': 'off',
      'no-unused-vars': ['warn', { caughtErrors: 'none' }],
    },
  },
];
