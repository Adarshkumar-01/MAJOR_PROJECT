import api from "./axios"

export const getProgress = async () => {

  const response = await api.get(
    "/progress"
  )

  return response.data
}

export const getUnlockStatus = async () => {

  const response = await api.get(
    "/progress/unlock-status"
  )

  return response.data
}
export const getAdaptiveProblem = async(

  conceptId,

  sameLevel = false

) =>{

    const response = await api.get(

     `/adaptive/next-problem/${conceptId}?same_level=${sameLevel}`
    )

    return response.data
}