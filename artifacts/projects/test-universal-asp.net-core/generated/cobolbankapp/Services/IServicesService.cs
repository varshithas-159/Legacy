using System.Threading.Tasks;

namespace ModernizedApp.Services
{
    public interface IServicesService
    {
        Task<object> CheckbalanceAsync(object? parameters = null);
        Task<object> ProcessdepositAsync(object? parameters = null);
        Task<object> ProcesswithdrawalAsync(object? parameters = null);
        Task<object> ExecutetransferAsync(object? parameters = null);
    }
}