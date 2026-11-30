const serializeSchema = (schema: object) =>
  JSON.stringify(schema).replace(/</g, '\\u003c')

export default serializeSchema
