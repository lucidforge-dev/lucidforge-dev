module.exports = {
  floatPrecision: 1,
  plugins: [
    'removeComments', 'removeMetadata', 'removeEditorsNSData',
    { name: 'cleanupNumericValues', params: { floatPrecision: 1 } },
    { name: 'convertPathData', params: { floatPrecision: 1 } },
    'removeEmptyAttrs', 'removeEmptyContainers',
  ],
}
