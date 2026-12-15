
import type { Server } from "@/server/interface"
import { httpImplementation } from "@/server/http/implementation"
import { mockImplementation } from "@/server/mock/implementation"

import { config } from "./config"

let server: Server

switch (config.VITE_SERVER_IMPLEMENTATION) {
    case "http":
        server = httpImplementation
        break
    case "mock":
        server = mockImplementation
        break
    default:
        throw new Error(`Unknown server implementation: ${config.VITE_SERVER_IMPLEMENTATION}`)
}

export { server }