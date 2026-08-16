import api from "./axios"

export const getMyBlockchainAchievements = async () => {

  const response = await api.get(
    "/blockchain/achievements"
  )

  return response.data
}
