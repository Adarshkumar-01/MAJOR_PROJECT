import { create } from "zustand"

const usePracticeStore = create((set) => ({

  code: "",

  currentProblem: null,

  submissionResult: null,

  setCode: (newCode) => set({

    code: newCode,
  }),

  setProblem: (problem) => set({

    currentProblem: problem,
  }),

  setSubmissionResult: (result) => set({

    submissionResult: result,
  }),
}))

export default usePracticeStore