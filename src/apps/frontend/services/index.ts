import AccountService from "frontend/services/account.service";
import APIService from "frontend/services/api.service";
import AuthService from "frontend/services/auth.service";
import ResetPasswordService from "frontend/services/reset-password.service";
import TaskService from "./task.service";

export const taskService = new TaskService();

export {
  AccountService,
  APIService,
  AuthService,
  ResetPasswordService,
};
