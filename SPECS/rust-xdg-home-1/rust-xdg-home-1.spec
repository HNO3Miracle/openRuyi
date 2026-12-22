# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name xdg-home
%global full_version 1.3.0
%global pkgname xdg-home-1

Name:           rust-xdg-home-1
Version:        1.3.0
Release:        %autorelease
Summary:        Rust crate "xdg-home"
License:        MIT
URL:            https://github.com/zeenix/xdg-home
#!RemoteAsset:  sha256:ec1cdab258fb55c0da61328dc52c8764709b249011b2cad0454c72f0bf10a1f6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.0
Requires:       crate(windows-sys-0.59/default) >= 0.59.0
Requires:       crate(windows-sys-0.59/win32-foundation) >= 0.59.0
Requires:       crate(windows-sys-0.59/win32-system-com) >= 0.59.0
Requires:       crate(windows-sys-0.59/win32-ui-shell) >= 0.59.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "xdg-home"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
