using System.Threading.Tasks;

namespace ModernizedApp.Services
{
    public interface IBankingserviceService
    {
        Task<object> BankbalanceAsync(object? parameters = null);
        Task<object> BankdepositAsync(object? parameters = null);
        Task<object> BankwithdrawAsync(object? parameters = null);
        Task<object> BanktransferAsync(object? parameters = null);
    }
}