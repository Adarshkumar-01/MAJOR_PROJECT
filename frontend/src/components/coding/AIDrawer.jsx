import { motion, AnimatePresence }
from "framer-motion"

function AIDrawer({

  isOpen,

  onClose,

  title,

  children
}) {

  return (

    <AnimatePresence>

      {

        isOpen && (

          <>

            {/* Overlay */}

            <motion.div

              initial={{ opacity: 0 }}

              animate={{ opacity: 1 }}

              exit={{ opacity: 0 }}

              onClick={onClose}

              className="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
            />

            {/* Drawer */}

            <motion.div

              initial={{ x: 500 }}

              animate={{ x: 0 }}

              exit={{ x: 500 }}

              transition={{

                type: "spring",

                damping: 25
              }}

              className="fixed top-0 right-0 h-full w-[500px] bg-[#0B1120] border-l border-white/10 z-50 p-6 overflow-y-auto"
            >

              {/* Header */}

              <div className="flex items-center justify-between mb-8">

                <h2 className="text-3xl font-bold">

                  {title}
                </h2>

                <button

                  onClick={onClose}

                  className="text-gray-400 hover:text-white text-2xl"
                >

                  ✕
                </button>

              </div>

              {/* Content */}

              <div>

                {children}

              </div>

            </motion.div>

          </>
        )
      }

    </AnimatePresence>
  )
}

export default AIDrawer