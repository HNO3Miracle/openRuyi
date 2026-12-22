# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name dns-lookup
%global full_version 3.0.1
%global pkgname dns-lookup-3

Name:           rust-dns-lookup-3
Version:        3.0.1
Release:        %autorelease
Summary:        Rust crate "dns-lookup"
License:        MIT OR Apache-2.0
URL:            https://github.com/keeperofdakeys/dns-lookup/
#!RemoteAsset:  sha256:6e39034cee21a2f5bbb66ba0e3689819c4bb5d00382a282006e802a7ffa6c41d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(libc-0.2/default) >= 0.2.0
Requires:       crate(socket2-0.6/default) >= 0.6.0
Requires:       crate(windows-sys-0.60/default) >= 0.60.0
Requires:       crate(windows-sys-0.60/win32-foundation) >= 0.60.0
Requires:       crate(windows-sys-0.60/win32-networking-winsock) >= 0.60.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Also includes getaddrinfo and getnameinfo wrappers for libc variants.
Source code for takopackized Rust crate "dns-lookup"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
