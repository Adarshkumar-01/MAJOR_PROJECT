function AIActionBar({

  onOpenDrawer
}) {

  const buttons = [
    "Analysis",
    "AI Review",
    "Optimization",
    "Plagiarism"
]

  return (

    <div className="glass-card px-6 py-5 flex items-center gap-4">

      {

        buttons.map((btn) => (

          <button

            key={btn}

            onClick={() =>

              onOpenDrawer(btn)
            }

            className="px-5 py-2 rounded-xl bg-white/10 border border-white/10 hover:bg-white/20 transition-all"
          >

            {btn}

          </button>
        ))
      }

    </div>
  )
}

export default AIActionBar