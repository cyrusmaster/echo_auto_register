@echo off
setlocal enabledelayedexpansion

title MachineGuid 修改工具 - 执行过程显示
echo ========================================
echo      MachineGuid 修改工具
echo ========================================
echo.

:: 设置注册表路径和值名称
set "regPath=HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Cryptography"
set "valueName=MachineGuid"
echo [信息] 注册表路径: %regPath%
echo [信息] 值名称: %valueName%
echo.

:: 获取当前的MachineGuid
echo [步骤1] 正在查询注册表...
for /f "tokens=3" %%a in ('reg query "%regPath%" /v "%valueName%" 2^>nul') do (
    set "currentGuid=%%a"
)
echo [结果] 注册表查询命令执行完成

if "!currentGuid!"=="" (
    echo [错误] 无法读取注册表值
    echo [提示] 请检查：
    echo        1. 是否以管理员身份运行
    echo        2. 注册表路径是否存在
    echo        3. MachineGuid 值是否存在
    pause
    exit /b 1
)

echo [成功] 当前 MachineGuid: !currentGuid!
echo.

:: 获取最后三位数字
set "lastThree=!currentGuid:~-3!"
echo [步骤2] 提取最后三位数字: !lastThree!


:: 去掉前导零  新增逻辑
set "num=!lastThree!"
:removeLeadingZero
if "!num!"=="" set "num=0"
if "!num:~0,1!"=="0" set "num=!num:~1!" & goto removeLeadingZero

:: 转换为数字并加一  这里逻辑需要修改 如果数字以 0 开头，就被当作 八进制（octal）解析。
set /a "newNumber=!num! + 1"
echo [计算] !lastThree! → !num! + 1 = !newNumber!

:: 格式化新的后三位
if !newNumber! lss 10 (
    set "newLastThree=00!newNumber!"
    echo [格式化] !newNumber! → 00!newNumber!
) else if !newNumber! lss 100 (
    set "newLastThree=0!newNumber!"
    echo [格式化] !newNumber! → 0!newNumber!
) else (
    set "newLastThree=!newNumber!"
    echo [格式化] !newNumber! → !newNumber!
)

:: 构建新的GUID（替换最后三位）
set "newGuid=!currentGuid:~0,-3!!newLastThree!"
echo [步骤3] 构建新GUID:
echo         原GUID前部: !currentGuid:~0,-3!
echo         新后三位: !newLastThree!
echo         完整新GUID: !newGuid!
echo.

:: 显示对比
echo [对比] 原值: !currentGuid!
echo [对比] 新值: !newGuid!
echo.

:: 确认是否更新
:confirm
set "confirm="
set /p "confirm=[确认] 是否更新注册表？(y/n): "
if /i "!confirm!"=="y" goto update
if /i "!confirm!"=="n" goto cancel
echo [提示] 请输入 y 或 n
goto confirm



:update

echo [步骤4] 正在更新注册表...
reg add "%regPath%" /v "%valueName%" /d "!newGuid!" /f
if !errorlevel! equ 0 (
    echo [成功] 注册表更新成功！
    echo [完成] 新 MachineGuid 已生效
) else (
    echo [错误] 无法更新注册表，错误代码: !errorlevel!
)
goto end

:cancel
echo [信息] 操作已取消

:end
echo.
echo ========================================
echo     执行完成，按任意键退出...
echo ========================================
pause >nul