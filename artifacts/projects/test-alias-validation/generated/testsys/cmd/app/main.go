package main

import (
    "fmt"
    "os"
    "github.com/gin-gonic/gin"
    "testsys/internal/handlers"
    "testsys/internal/services"
)

func main() {
    r := gin.Default()

    svc := services.NewDomainService()
    h := handlers.NewHandler(svc)

    r.GET("/health", h.Health)
    r.GET("/api/info", h.Info)
    r.POST("/api/operations/:op", h.ExecuteOperation)
	r.HTTPMETHOD.GET("/api/api/testsys_records/{code}", h.Gettestsysrecord)
	r.HTTPMETHOD.GET("/api/api/testsys_records", h.Listtestsysrecords)
	r.HTTPMETHOD.POST("/api/api/testsys_records", h.Createtestsysrecord)

    port := os.Getenv("PORT")
    if port == "" {
        port = "8080"
    }

    fmt.Printf("Gin server running on port :%s\n", port)
    r.Run(":" + port)
}