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

export const generateAIReview = async (submissionId) => {
    const response = await api.post(
        `/submission/${submissionId}/review`
    );

    return response.data;
};


export const generateAnalysis = async (submissionId) => {

    const response = await api.post(
        `/submission/${submissionId}/analysis`
    )

    return response.data
}

export const generateOptimization = async (submissionId) => {

    const response = await api.post(
        `/submission/${submissionId}/optimization`
    )

    return response.data
}


export const generatePlagiarism = async (submissionId) => {

    const response = await api.post(
        `/submission/${submissionId}/plagiarism`
    )

    return response.data
}