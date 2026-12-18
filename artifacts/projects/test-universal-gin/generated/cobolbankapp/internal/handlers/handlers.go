package handlers

import (
    "net/http"
    "github.com/gin-gonic/gin"
    "cobolbankapp/internal/services"
)

type Handler struct {
    service *services.DomainService
}

func NewHandler(service *services.DomainService) *Handler {
    return &Handler{service: service}
}

func (h *Handler) Health(c *gin.Context) {
    c.JSON(http.StatusOK, gin.H{"status": "healthy", "service": "cobolbankapp"})
}

func (h *Handler) Info(c *gin.Context) {
    c.JSON(http.StatusOK, gin.H{
        "framework": "Gin",
        "language": "Go",
        "version": "1.21",
    })
}

func (h *Handler) ExecuteOperation(c *gin.Context) {
    op := c.Param("op")
    res, err := h.service.ProcessOperation(op, nil)
    if err != nil {
        c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
        return
    }
    c.JSON(http.StatusOK, res)
}

func (h *Handler) Getbankbalance(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "GET_bank_balance",
        "data":      body,
    })
}

func (h *Handler) Postbankdeposit(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "POST_bank_deposit",
        "data":      body,
    })
}

func (h *Handler) Postbankwithdraw(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "POST_bank_withdraw",
        "data":      body,
    })
}

func (h *Handler) Postbanktransfer(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "POST_bank_transfer",
        "data":      body,
    })
}

func (h *Handler) Bankbalance(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "bank_balance",
        "data":      body,
    })
}

func (h *Handler) Bankdeposit(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "bank_deposit",
        "data":      body,
    })
}

func (h *Handler) Bankwithdraw(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "bank_withdraw",
        "data":      body,
    })
}

func (h *Handler) Banktransfer(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "bank_transfer",
        "data":      body,
    })
}