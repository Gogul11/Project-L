import api from "@/api";

export const get_chats = async () => {
    try{
        const response = await api.get("/chat/get_all_chats")

        return response.data
    }
    catch(error : any){
        console.warn(error.message)
    }
}

export const get_chat_messages = async (chat_id : string) => {
    try {
        const response = await api.get(`/chat/get_chat_message/${chat_id}`)

        return response.data
    }
    catch(error : any){
        console.warn(error.message)
    }
}

export const post_message = async (prompt : string, chat_id : string) => {
    try{
        const response = await api.post(
            '/chat/reply',
            {
                "query" : prompt,
                "chat_id" : parseInt(chat_id)
            }
        )

        return response.data
    }
    catch(error : any){
        console.warn(error.message)
    }
}


export const create_new_chat = async () => {
    try{
        const response = await api.post('/chat/create_chat')
        // console.log(response)

        return response.data
    }
    catch(error : any){
        console.warn(error.message)
    }
}