import api from "./axios"

export const submitCode =
  async (payload) => {

    const response =
      await api.post(

        "/submit-code",

        payload
      )

    return response.data
}