const nextJest = require('next/jest')({
  // Provide the path to your next app
  dir: './',
  // Add more options here
});

const customConfig = {
  // Add more custom options here
  moduleNameMapper: {
    // Handle module aliases
    '^@/(.*)$': '<rootDir>/src/$1',
  },
  testEnvironment: 'jest-environment-jsdom',
  setupFilesAfterEnv: ['<rootDir>/jest.setup.js'],
};

module.exports = nextJest(customConfig);


