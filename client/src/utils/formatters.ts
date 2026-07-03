export function formatText(value: string){
    return value.replace("_", " ")
}

export const formatTime = (datetime: string) => {
  return new Date(datetime).toLocaleTimeString("en-GB", {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  })
}


export const appointmentStatusMap = {
    waiting: {
        label: "Waiting",
        description: "Patients not yet checked in",
    },
    in_progress: {
        label: "In progress",
        description: "Currently being seen",
    },
    completed: {
        label: "Completed",
        description: "Closed for the day",
    },
    no_show: {
        label: "No-show",
        description: "Still pending follow-up",
    },
} as const;