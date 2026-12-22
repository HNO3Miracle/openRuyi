# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           log
%define go_import_path  github.com/phuslu/log

Name:           go-github-phuslu-log
Version:        1.0.132
Release:        %autorelease
Summary:        Structured logging library for Go
License:        MIT
URL:            https://github.com/phuslu/log
#!RemoteAsset:  sha256:6bcd09883d6d7f594cfa214af7ca0f854db4f4e8737f9697bea86968e333361b
Source0:        https://github.com/phuslu/log/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Select the matching output when stale rotated files are present.
Patch2000:      2000-select-the-matching-file-writer-output.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Phuslu log provides high-performance structured logging, console and rotating
file writers, and standard-library logging integration.

%prep -a
# Separate Go modules with their own versions; they are not packaged here.
rm -rf otel

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
