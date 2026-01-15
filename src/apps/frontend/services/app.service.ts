import axios, { AxiosInstance, CreateAxiosDefaults } from 'axios';

export default class AppService {
  appHost: string;

  constructor() {
    this.appHost = `${window.location.protocol}//${window.location.host}`;
  }

  static getAxiosInstance(config?: CreateAxiosDefaults): AxiosInstance {
    const instance = axios.create(config);

    // Attach JWT token automatically
    instance.interceptors.request.use((request) => {
      const token = localStorage.getItem('access_token');

      if (token) {
        request.headers.Authorization = `Bearer ${token}`;
      }

      return request;
    });

    return instance;
  }
}
