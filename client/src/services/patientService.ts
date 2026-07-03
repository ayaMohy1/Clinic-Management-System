import api from "@/api/axios.ts";
import type { Patient, PatientPayload} from "@/types/patients.ts"

export const getAllPatients= async ()=>{
    const response=await api.get<Patient[]>("/patient/all")
    return response.data
}