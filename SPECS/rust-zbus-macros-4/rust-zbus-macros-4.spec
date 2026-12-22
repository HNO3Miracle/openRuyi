# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name zbus_macros
%global full_version 4.4.0
%global pkgname zbus-macros-4

Name:           rust-zbus-macros-4
Version:        4.4.0
Release:        %autorelease
Summary:        Rust crate "zbus_macros"
License:        MIT
URL:            https://github.com/dbus2/zbus/
#!RemoteAsset:  sha256:267db9407081e90bbfa46d841d3cbc60f59c0351838c4bc65199ecd79ab1983e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro-crate-3/default) >= 3.1.0
Requires:       crate(proc-macro2-1/default) >= 1.0.81
Requires:       crate(quote-1/default) >= 1.0.36
Requires:       crate(syn-2/default) >= 2.0.64
Requires:       crate(syn-2/extra-traits) >= 2.0.64
Requires:       crate(syn-2/fold) >= 2.0.64
Requires:       crate(syn-2/full) >= 2.0.64
Requires:       crate(zvariant-utils-2/default) >= 2.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "zbus_macros"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
