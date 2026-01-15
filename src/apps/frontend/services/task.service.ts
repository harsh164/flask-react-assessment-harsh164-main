import APIService from "./api.service";

export type Task = {
  id: string;
  title: string;
  description: string;
};

class TaskService extends APIService {

  async getTasks(accountId: string) {
    return this.apiClient.get(`/accounts/${accountId}/tasks`);
  }

  async createTask(accountId: string, title: string, description: string) {
    return this.apiClient.post(`/accounts/${accountId}/tasks`, {
      title,
      description,
    });
  }

  async updateTask(accountId: string, taskId: string, title: string, description: string) {
    return this.apiClient.patch(`/accounts/${accountId}/tasks/${taskId}`, {
      title,
      description,
    });
  }

  async deleteTask(accountId: string, taskId: string) {
    return this.apiClient.delete(`/accounts/${accountId}/tasks/${taskId}`);
  }
}

export const taskService = new TaskService();
export default TaskService;
