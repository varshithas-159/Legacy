using System.Threading.Tasks;

namespace ModernizedApp.Services
{
    public interface ICustomdomainserviceService
    {
        Task<object> GettestsysrecordAsync(object? parameters = null);
        Task<object> ListtestsysrecordsAsync(object? parameters = null);
        Task<object> CreatetestsysrecordAsync(object? parameters = null);
    }
}