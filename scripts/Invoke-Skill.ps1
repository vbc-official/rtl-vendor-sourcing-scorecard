<#
.SYNOPSIS
PowerShell runner for standalone skill repository rtl-vendor-sourcing-scorecard.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/rtl-vendor-sourcing-scorecard'
)

$ErrorActionPreference = 'Stop'
$SkillId = '213'
$SkillSlug = 'rtl-vendor-sourcing-scorecard'
$RepoUrl = 'https://github.com/vbc-official/rtl-vendor-sourcing-scorecard.git'

$RequiredInputs = @(
    @{ Field = 'Nhu cầu nguồn hàng'; Detail = 'Nhóm sản phẩm cần tìm, tiêu chuẩn kỹ thuật/chất lượng, sản lượng dự kiến và mức giá mục tiêu.' },
    @{ Field = 'Hồ sơ pháp lý NCC'; Detail = 'Giấy chứng nhận ĐKDN, thông tin tài khoản ngân hàng, hồ sơ công bố chất lượng/VSATTP/CO-CQ (nếu ngành đặc thù).' },
    @{ Field = 'Dữ liệu lịch sử giao nhận'; Detail = 'Tổng số đơn PO đã đặt, số đơn giao đúng hạn/đủ lượng, tỷ lệ hàng lỗi trả về (Defect Rate) trong kỳ.' },
    @{ Field = 'Điều khoản thương mại'; Detail = 'Giá vốn, công nợ (Net 15/30/45), MOQ, chính sách đổi trả hàng cận date/lỗi và hỗ trợ marketing.' }
)
$Checklist = @(
    'Bộ tiêu chí thẩm định và Checklist Onboarding nhà cung cấp mới (Pháp lý - Chất lượng - Năng lực).',
    'Mẫu Yêu cầu báo giá (RFQ) so sánh nhiều nhà cung cấp trên cùng một hệ quy chiếu.',
    'Bảng chấm điểm Nhà cung cấp (Vendor Scorecard) tự động tính điểm và phân hạng A/B/C/D.',
    'Mẫu Biên bản đánh giá định kỳ và Yêu cầu khắc phục (CAPA) gửi nhà cung cấp.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tìm kiếm, đánh giá và chấm điểm nhà cung cấp hàng hóa định kỳ'
            Category = 'Bán lẻ, POS, Kho vận & Chuỗi cung ứng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
