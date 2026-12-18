package main

import (
    "fmt"
    "os"
    "github.com/gin-gonic/gin"
    "cobolbankapp/internal/handlers"
    "cobolbankapp/internal/services"
)

func main() {
    r := gin.Default()

    svc := services.NewDomainService()
    h := handlers.NewHandler(svc)

    r.GET("/health", h.Health)
    r.GET("/api/info", h.Info)
    r.POST("/api/operations/:op", h.ExecuteOperation)
	r.HTTPMETHOD.GET("/api/bank/balance", h.Getbankbalance)
	r.HTTPMETHOD.POST("/api/bank/deposit", h.Postbankdeposit)
	r.HTTPMETHOD.POST("/api/bank/withdraw", h.Postbankwithdraw)
	r.HTTPMETHOD.POST("/api/bank/transfer", h.Postbanktransfer)
	r.HTTPMETHOD.GET("/api/bank/balance", h.Bankbalance)
	r.HTTPMETHOD.POST("/api/bank/deposit", h.Bankdeposit)
	r.HTTPMETHOD.POST("/api/bank/withdraw", h.Bankwithdraw)
	r.HTTPMETHOD.POST("/api/bank/transfer", h.Banktransfer)

    port := os.Getenv("PORT")
    if port == "" {
        port = "8080"
    }

    fmt.Printf("Gin server running on port :%s\n", port)
    r.Run(":" + port)
}