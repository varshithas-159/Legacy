package handlers

import (
    "net/http"
    "github.com/gin-gonic/gin"
    "testsys/internal/services"
)

type Handler struct {
    service *services.DomainService
}

func NewHandler(service *services.DomainService) *Handler {
    return &Handler{service: service}
}

func (h *Handler) Health(c *gin.Context) {
    c.JSON(http.StatusOK, gin.H{"status": "healthy", "service": "testsys"})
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

func (h *Handler) Gettestsysrecord(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "get_testsysrecord",
        "data":      body,
    })
}

func (h *Handler) Listtestsysrecords(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "list_testsys_records",
        "data":      body,
    })
}

func (h *Handler) Createtestsysrecord(c *gin.Context) {
    var body map[string]interface{}
    _ = c.ShouldBindJSON(&body)
    c.JSON(http.StatusOK, gin.H{
        "status":    "success",
        "operation": "create_testsysrecord",
        "data":      body,
    })
}