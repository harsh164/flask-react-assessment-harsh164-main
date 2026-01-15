import APIService from 'frontend/services/api.service';
import { AccessToken, ApiResponse, PhoneNumber } from 'frontend/types';
import { JsonObject } from 'frontend/types/common-types';

export default class AuthService extends APIService {
  signup = async (
    firstName: string,
    lastName: string,
    username: string,
    password: string,
  ): Promise<ApiResponse<void>> =>
    this.apiClient.post('/accounts', {
      first_name: firstName,
      last_name: lastName,
      username,
      password,
    });

  login = async (
    username: string,
    password: string,
  ): Promise<ApiResponse<AccessToken>> => {
    const response = await this.apiClient.post<JsonObject>('/access-tokens', {
      username,
      password,
    });

    const accessToken = new AccessToken(response.data);

    // ✅ Save token for all future API calls
    localStorage.setItem('access_token', accessToken.token);
    localStorage.setItem('account_id', accessToken.accountId);

    return new ApiResponse(accessToken);
  };

  sendOTP = async (phoneNumber: PhoneNumber): Promise<ApiResponse<void>> =>
    this.apiClient.post('/accounts', {
      phone_number: {
        country_code: phoneNumber.countryCode,
        phone_number: phoneNumber.phoneNumber,
      },
    });

  verifyOTP = async (
    phoneNumber: PhoneNumber,
    otp: string,
  ): Promise<ApiResponse<AccessToken>> => {
    const response = await this.apiClient.post<JsonObject>('/access-tokens', {
      phone_number: {
        country_code: phoneNumber.countryCode,
        phone_number: phoneNumber.phoneNumber,
      },
      otp_code: otp,
    });

    const accessToken = new AccessToken(response.data);

    // ✅ Save token
    localStorage.setItem('access_token', accessToken.token);
    localStorage.setItem('account_id', accessToken.accountId);

    return new ApiResponse(accessToken);
  };
}
