# Troubleshooting Guide - Aircraft Chat System

## Quick Fix Checklist

If the chat system is not responding, follow these steps:

### 1. Check Server Status
```bash
# Test if Odoo server is running
curl http://localhost:8069
```

### 2. Verify Module Installation
- Go to Odoo Apps menu
- Search for "Aircraft Management"
- Ensure it's installed and active

### 3. Check Demo Data
- Go to Aircraft Management > Aircraft
- Verify there are aircraft records
- Go to Aircraft Management > Routes
- Verify there are route records

### 4. Test API Endpoints
```bash
# Test chat API
curl -X POST http://localhost:8069/api/aircraft/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Search for aircraft Boeing 747"}'

# Test aircraft search
curl "http://localhost:8069/api/aircraft/search?name=Boeing%20747"

# Test route search
curl "http://localhost:8069/api/flights/route?from_city=Paris&to_city=London"
```

## Common Issues and Solutions

### Issue: "404 Not Found" Errors
**Cause**: Odoo server not running or module not installed
**Solution**:
1. Start Odoo server: `python start_server.py`
2. Install the Aircraft Management module
3. Restart Odoo server

### Issue: "No data returned" in chat
**Cause**: No demo data loaded or database empty
**Solution**:
1. Install module with demo data
2. Or manually create test data:
   ```python
   # In Odoo shell
   aircraft = env['aircraft.aircraft'].create({
       'name': 'Boeing 747',
       'registration': 'N747BA',
       'manufacturer': 'Boeing',
       'aircraft_type': 'commercial',
       'status': 'active'
   })
   ```

### Issue: JavaScript errors in browser console
**Cause**: Frontend issues or API problems
**Solution**:
1. Clear browser cache
2. Check browser console for specific errors
3. Verify API endpoints are accessible

### Issue: "Connection refused" errors
**Cause**: Odoo server not running on expected port
**Solution**:
1. Check if Odoo is running: `ps aux | grep odoo`
2. Start server: `python start_server.py`
3. Verify port 8069 is not blocked by firewall

### Issue: Module installation fails
**Cause**: Missing dependencies or configuration issues
**Solution**:
1. Install required dependencies:
   ```bash
   pip install requests
   ```
2. Check Odoo logs for specific errors
3. Verify Python version compatibility

## Debug Mode

Enable debug mode to see detailed error messages:

```bash
# Start Odoo with debug flags
python -m odoo --addons-path=. --dev=all --log-level=debug
```

## Log Files

Check Odoo logs for errors:
- **Linux/Mac**: `~/.local/share/Odoo/logs/odoo.log`
- **Windows**: `%APPDATA%\Odoo\logs\odoo.log`

## Testing Commands

### Test Chat Functionality
```bash
python test_chat.py
```

### Test Individual Components
```python
# Test aircraft search
import requests
response = requests.post('http://localhost:8069/api/aircraft/chat', 
                        json={'message': 'Search for aircraft Boeing 747'})
print(response.json())

# Test route search
response = requests.post('http://localhost:8069/api/aircraft/chat', 
                        json={'message': 'Find flights from Paris to London'})
print(response.json())
```

## Performance Issues

### Slow Response Times
1. Check database performance
2. Verify indexes on search fields
3. Monitor server resources

### Memory Issues
1. Restart Odoo server
2. Check for memory leaks in custom code
3. Monitor system resources

## Security Considerations

1. **CSRF Protection**: Disabled for API endpoints (for testing)
2. **Authentication**: Public access enabled (for demo)
3. **Input Validation**: Basic validation implemented

For production use:
- Enable CSRF protection
- Implement proper authentication
- Add input sanitization
- Use HTTPS

## Getting Help

If issues persist:
1. Check Odoo community forums
2. Review Odoo documentation
3. Check module logs for specific errors
4. Test with minimal configuration
