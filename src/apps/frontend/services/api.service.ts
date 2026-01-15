import { AxiosInstance } from 'axios';
import AppService from './app.service';

export default class APIService extends AppService {
  apiClient: AxiosInstance;
  apiUrl: string;

  constructor() {
    super();
    this.apiUrl = `${this.appHost}/api`;

    this.apiClient = APIService.getAxiosInstance({
      baseURL: this.apiUrl,
    });

    // Attach token automatically
    this.apiClient.interceptors.request.use((config) => {
      const token = localStorage.getItem('access_token');

      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }

      return config;
    });
  }
}
