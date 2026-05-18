import { create } from "zustand"

const usePracticeStore = create((set) => ({

  code: "",

  currentProblem: null,

  loadingProblem: false,

  submissionResult: null,

  submitting: false,

  setCode: (newCode) => set({

    code: newCode,
  }),

  setProblem: (problem) => set({

    currentProblem: problem,
  }),

  setLoadingProblem: (value) => set({

    loadingProblem: value,
  }),

  setSubmissionResult: (result) => set({

    submissionResult: result,
  }),

  setSubmitting: (value) => set({

    submitting: value,
  }),
activeDrawer: null,

setActiveDrawer: (drawer) => set({

  activeDrawer: drawer,
}),
}))

export default usePracticeStore