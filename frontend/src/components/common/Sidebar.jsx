import { NavLink } from "react-router-dom"

import {

  LayoutDashboard,

  BookOpen,

  User,

  LogOut

} from "lucide-react"

import useAuthStore from "../../store/authStore"

function Sidebar() {

  const logout =
    useAuthStore(
      (state) => state.logout
    )

  const navItems = [

    {
      label: "Dashboard",
      icon: <LayoutDashboard size={20} />,
      path: "/dashboard",
    },

    {
      label: "Learn",
      icon: <BookOpen size={20} />,
      path: "/learn/1",
    },

    {
      label: "Profile",
      icon: <User size={20} />,
      path: "/profile",
    },
  ]

  const handleLogout = () => {

    logout()

    window.location.href = "/login"
  }

  return (

    <div className="w-[260px] min-h-screen border-r border-white/10 bg-white/5 backdrop-blur-xl p-6 flex flex-col">

      {/* Logo */}

      <div className="mb-10">

        <h1 className="text-2xl font-bold bg-gradient-to-r from-purple-400 to-cyan-400 bg-clip-text text-transparent">

          AI Tutor
        </h1>

        <p className="text-gray-400 text-sm mt-2">

          Adaptive Learning Platform
        </p>
      </div>

      {/* Nav */}

      <div className="flex flex-col gap-3 flex-1">

        {navItems.map((item) => (

          <NavLink

            key={item.label}

            to={item.path}

            className={({ isActive }) =>

              `flex items-center gap-3 px-4 py-3 rounded-xl transition-all

              ${isActive

                ? "bg-gradient-to-r from-purple-600/30 to-cyan-500/20 border border-purple-500/30"

                : "hover:bg-white/10"
              }`
            }
          >

            {item.icon}

            <span>

              {item.label}
            </span>

          </NavLink>
        ))}
      </div>

      {/* Logout */}

      <button

        onClick={handleLogout}

        className="flex items-center gap-3 px-4 py-3 rounded-xl bg-red-500/10 border border-red-500/20 hover:bg-red-500/20 transition-all"
      >

        <LogOut size={20} />

        Logout
      </button>
    </div>
  )
}

export default Sidebar