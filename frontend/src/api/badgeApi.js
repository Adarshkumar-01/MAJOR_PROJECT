import api from "./axios"

export const getUserBadges = async () => {

  const response = await api.get(
    "/badges/"
  )

  return response.data
}
