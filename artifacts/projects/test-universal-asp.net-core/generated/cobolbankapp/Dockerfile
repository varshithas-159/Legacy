FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
WORKDIR /src
COPY ["cobolbankapp.csproj", "./"]
RUN dotnet restore "cobolbankapp.csproj"
COPY . .
RUN dotnet build "cobolbankapp.csproj" -c Release -o /app/build
RUN dotnet publish "cobolbankapp.csproj" -c Release -o /app/publish

FROM mcr.microsoft.com/dotnet/aspnet:8.0
WORKDIR /app
COPY --from=build /app/publish .
EXPOSE 8080
ENV ASPNETCORE_URLS=http://+:8080
ENTRYPOINT ["dotnet", "cobolbankapp.dll"]