import api from "./axios"

export const getConceptById = async (
  conceptId
) => {

  const response = await api.get(

    `/concepts/${conceptId}`
  )

  return response.data
}