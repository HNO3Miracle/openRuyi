# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name url
%global full_version 2.5.9
%global pkgname url-2

Name:           rust-url-2
Version:        2.5.9
Release:        %autorelease
Summary:        Rust crate "url"
License:        MIT OR Apache-2.0
URL:            https://github.com/servo/rust-url
#!RemoteAsset:  sha256:f00cd2407bb42c0ef17be88d4cf020f5cceffd121665bac9b8b9493a369b3b1a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(form-urlencoded-1/alloc) >= 1.2.3
Requires:       crate(idna-1/alloc) >= 1.1.0
Requires:       crate(idna-1/compiled-data) >= 1.1.0
Requires:       crate(percent-encoding-2/alloc) >= 2.3.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/debugger-visualizer) = %{version}
Provides:       crate(%{pkgname}/expose-internals) = %{version}

%description
Source code for takopackized Rust crate "url"

%package     -n %{name}+serde
Summary:        URL library for Rust, based on the WHATWG URL Standard - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1) >= 1.0.0
Requires:       crate(serde-derive-1) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust url crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        URL library for Rust, based on the WHATWG URL Standard - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(form-urlencoded-1/alloc) >= 1.2.3
Requires:       crate(form-urlencoded-1/std) >= 1.2.3
Requires:       crate(idna-1/alloc) >= 1.1.0
Requires:       crate(idna-1/compiled-data) >= 1.1.0
Requires:       crate(idna-1/std) >= 1.1.0
Requires:       crate(percent-encoding-2/alloc) >= 2.3.2
Requires:       crate(percent-encoding-2/std) >= 2.3.2
Requires:       crate(serde-1/std) >= 1.0.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust url crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
