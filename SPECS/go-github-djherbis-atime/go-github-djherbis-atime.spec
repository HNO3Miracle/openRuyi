# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           atime
%define go_import_path  github.com/djherbis/atime

Name:           go-github-djherbis-atime
Version:        1.1.0
Release:        %autorelease
Summary:        Provides a platform-independent way to get atimes for files
License:        MIT
URL:            https://github.com/djherbis/atime
#!RemoteAsset:  sha256:30c7b31f47371a8f5af3d573d096200218cfcb39234306ce8ef999c7ba1fda2a
Source0:        https://github.com/djherbis/atime/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Looking for ctime or btime? Checkout (https://github.com/djherbis/times)

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
