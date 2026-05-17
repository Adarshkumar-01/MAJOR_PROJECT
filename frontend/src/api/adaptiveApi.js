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