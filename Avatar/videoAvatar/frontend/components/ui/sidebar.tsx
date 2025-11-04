import * as React from "react"
import { cn } from "@/lib/utils"
import { Button } from "@/components/ui/button"
import { 
  Home, 
  Video, 
  BarChart3, 
  Settings, 
  Users,
  Mic,
  MessageSquare
} from "lucide-react"

interface SidebarProps extends React.HTMLAttributes<HTMLDivElement> {}

const Sidebar = React.forwardRef<HTMLDivElement, SidebarProps>(
  ({ className, ...props }, ref) => {
    const [activeItem, setActiveItem] = React.useState("dashboard")

    const menuItems = [
      { id: "dashboard", label: "Dashboard", icon: BarChart3 },
      { id: "conversations", label: "Conversations", icon: MessageSquare },
      { id: "video-call", label: "Video Call", icon: Video },
      { id: "agents", label: "Agents", icon: Users },
      { id: "settings", label: "Settings", icon: Settings },
    ]

    return (
      <div
        ref={ref}
        className={cn(
          "flex h-full w-64 flex-col bg-blue-900 text-white",
          className
        )}
        {...props}
      >
        <div className="flex h-16 items-center px-6">
          <h1 className="text-xl font-bold">VideoAvatar</h1>
        </div>
        <nav className="flex-1 space-y-1 px-3 py-4">
          {menuItems.map((item) => {
            const Icon = item.icon
            return (
              <Button
                key={item.id}
                variant={activeItem === item.id ? "secondary" : "ghost"}
                className={cn(
                  "w-full justify-start text-white",
                  activeItem === item.id
                    ? "bg-blue-800 text-white"
                    : "hover:bg-blue-800"
                )}
                onClick={() => setActiveItem(item.id)}
              >
                <Icon className="mr-2 h-4 w-4" />
                {item.label}
              </Button>
            )
          })}
        </nav>
        <div className="p-4 border-t border-blue-800">
          <div className="flex items-center">
            <div className="h-8 w-8 rounded-full bg-blue-600 flex items-center justify-center">
              <Mic className="h-4 w-4" />
            </div>
            <div className="ml-3">
              <p className="text-sm font-medium">Admin</p>
              <p className="text-xs text-blue-300">Online</p>
            </div>
          </div>
        </div>
      </div>
    )
  }
)
Sidebar.displayName = "Sidebar"

export { Sidebar }


