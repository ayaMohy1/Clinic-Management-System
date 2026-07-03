import api from "@/api/axios.ts";
import type { Doctor, DoctorPayload} from "@/types/doctors.ts"

export const getAllDoctors= async ()=>{
    const response=await api.get<Doctor[]>("/doctor/all")
    return response.data
}

export const getDoctorById=async (id:number)=>{
    const response = await api.get<Doctor>(`doctor/${id}`)
    return response.data
}